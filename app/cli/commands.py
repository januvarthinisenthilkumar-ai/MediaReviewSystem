
import argparse
import csv
from pathlib import Path
from app.concurrency.review_executor import ReviewExecutor
from app.services.user_service import UserService
from app.services.media_service import MediaService
from app.services.review_service import ReviewService
from app.services.recommendation_service import RecommendationService


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="media-review")
    parser.add_argument(
        "--version",
        action="store_true",
        help="Show the application version.",
    )
    parser.add_argument(
        "--notification",
        type=int,
        metavar="MEDIA_ID",
        help="Show unread notifications for a media ID.",
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("init-db", help="Create database tables.")

    # user register
    register_parser = subparsers.add_parser("register", help="Register a user.")
    register_parser.add_argument("--name", required=True, help="User name.")
    register_parser.add_argument("--email", required=True, help="User email.")

    find_parser = subparsers.add_parser("get-user", help="Find a user by ID.")
    find_parser.add_argument("--id", type=int, required=True, help="User ID.")

    #Media 
    media_parser = subparsers.add_parser("add_media", help="Add media.")
    media_parser.add_argument("--title", required=True)
    media_parser.add_argument("--media-type", required=True)
    media_parser.add_argument("--genre", required=True)

    find_media_parser=subparsers.add_parser("get-media",help="Find media by ID")
    find_media_parser.add_argument("--title",type=str,required=True)

    subparsers.add_parser("list", help="View all media.")
    subparsers.add_parser("get-top-rated", help="Show top-rated media.")

    # Add review
    review_parser = subparsers.add_parser(
        "add-review",
        help="Add a media review."
    )
    review_parser.add_argument("--user-id", type=int, required=True)
    review_parser.add_argument("--media-id", type=int, required=True)
    review_parser.add_argument("--rating", type=float, required=True)
    review_parser.add_argument("--comment", required=True)

    favorite_parser = subparsers.add_parser(
        "favorite",
        help="Mark media as a favorite.",
    )
    favorite_parser.add_argument("--user-id", type=int, required=True)
    favorite_parser.add_argument("--media-id", type=int, required=True)

    #get review
    find_review_parser=subparsers.add_parser("get-review",help="Get review for a movie")
    find_review_parser.add_argument("--media-name",required=True)

    #recommend
    recommend_parser=subparsers.add_parser("recommend", help="get recommendations")
    recommend_parser.add_argument("--user-id",type=int,required=True)
    recommend_parser.add_argument("--limit",type=int,default=5,help="Maximum number of recommendations.")

    bulk_parser = subparsers.add_parser("bulk-review",help="Add multiple reviews from a CSV file.",)
    bulk_parser.add_argument("--file", required=True, help="CSV file name.")
    bulk_parser.add_argument("--user-id", type=int, required=True)

    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.version:
        print("Media Review System 1.0")
        return

    if args.command == "init-db":
        from app.database.init_db import init_db

        init_db()
        return

    user_service = UserService()
    media_service=MediaService()
    review_service=ReviewService()
    recommend_service=RecommendationService()

    if args.notification is not None:
        rows = review_service.repository.get_notifications_by_media(args.notification)
        if not rows:
            print("No unread notifications found for this media.")
            return

        for row in rows:
            print(
                f"Notification ID={row['id']}, User ID={row['user_id']}, "
                f"Media={row['media_title']}, Reviewer={row['reviewer_name']}, "
                f"Rating={row['rating']}, Comment={row['comment']}"
            )
        return

    if args.command=="favorite":
        user = user_service.repository.get_by_id(args.user_id)
        media = media_service.repository.get_by_id(args.media_id)
        if user is None:
            print("User not found.")
            return
        if media is None:
            print("Media not found.")
            return

        review_service.repository.add_favorite(args.user_id, args.media_id)
        print(f"Media {args.media_id} added to favorites for user {args.user_id}.")
        return

    if args.command=="list":
        print_all_media(media_service)
        return

    #user registration
    if args.command == "register":
        try:
            user = user_service.register(args.name, args.email)
            print(f"User registered: id={user.id}, name={user.name}, email={user.email}")
        except Exception as exc:
            print(f"Could not register user: {exc}")
        return
    
    #get user
    elif args.command == "get-user":
        user = user_service.repository.get_by_id(args.id)
        if user:
            print(f"id={user.id}, name={user.name}, email={user.email}")
        else:
            print("User not found.")
        return
    
    #add media
    elif args.command=="add_media":
        media=media_service.create(args.title,args.media_type,args.genre)
        print(f"Media added successfully")
        return
    #get media
    elif args.command=='get-media':
        media=media_service.repository.get_by_title(args.title)
        print(f"Media: {media.title} , Type: {media.media_type} , Genre: {media.genre}" if media else"Media not found")
        return

    #add  review
    elif args.command=='add-review':
        try:
            review=review_service.add_review(
                args.user_id,
                args.media_id,
                args.rating,
                args.comment
            )
            print("Review submitted successfully!")
            print(f"Review ID: {review.id}")
            print(f"Rating: {review.rating}")
            print(f"Comment: {review.comment}")
        except ValueError as exc:
            print(f"could not submit review{exc}")
        return

    #get review
    elif args.command=='get-review':
            review=review_service.repository.get_by_id(args.media_name)
            if review:
                print(f"Name:{review.name},Title:{review.title},Rating:{review.rating},Comment:{review.comment},Date:{review.created_at}")
            else:
                print("Review not found")
            return
    
    #get top rated
    elif args.command=='get-top-rated':
        rows=media_service.repository.get_top_rated()
        if not rows:
            print("Not found")
        for row in rows:
            print(f"Title: {row['title']}, Type:{row['media_type']}, Genre:{row['genre']}, Average-rating: {row['avg_rating']}, Review Count: {row['review_count']} ")
        return
    
    #recommended media
    elif args.command=='recommend':
        rows = recommend_service.recommend_for_user(args.user_id, args.limit)
        if not rows:
            print("No recommendations found for this user.")
            return
        for row in rows:
            print(f"Title: {row['title']}, Type: {row['media_type']}, Genre: {row['genre']}, "
                  f"Average-rating: {row['avg_rating']}, Review Count: {row['review_count']}")
        return

    #bulk-review
    elif args.command == "bulk-review":
        review_service = ReviewService()
        executor = ReviewExecutor(max_workers=4)
        futures = []

        try:
            csv_path = Path(args.file)
            if not csv_path.is_absolute() and not csv_path.exists():
                project_csv_path = Path(__file__).resolve().parents[2] / "data" / csv_path
                if project_csv_path.exists():
                    csv_path = project_csv_path

            if not csv_path.exists():
                raise FileNotFoundError(f"CSV file not found: {csv_path}")

            with csv_path.open("r", newline="", encoding="utf-8") as csv_file:
                rows = csv.DictReader(csv_file)

                for row in rows:
                    future = executor.submit(
                        review_service.add_review,
                        args.user_id,
                        int(row["media_id"]),
                        float(row["rating"]),
                        row["comment"],
                    )
                    futures.append(future)

            for future in futures:
                try:
                    review = future.result()
                    print(
                        f"Review submitted: ID={review.id}, "
                        f"Media={review.media_id}, Rating={review.rating}"
                    )
                except Exception as exc:
                    print(f"Could not submit review: {exc}")

        except Exception as exc:
            print(f"Could not read CSV file: {exc}")

        finally:
            executor.shutdown(wait=True)

        return

def print_all_media(media_service) -> None:
    media_items = media_service.repository.list()
    if not media_items:
        print("No media found.")
        return
    for media in media_items:
        print(f"ID={media.id}, Title={media.title}, Type={media.media_type}, Genre={media.genre}")




    # interactive_menu(user_service,media_service,review_service)


# def interactive_menu(user_service,media_service,review_service) -> None:
#     while True:
#         print("\nMedia Review System")
#         print("1. Register user")
#         print("2. Find user by ID")
#         print("3. Add Media")
#         print("4. Find Media")
#         print("5. Add Review")
#         print("6. Get Review")
#         print("7. View All Media")
#         print("8. Exit")
       

#         choice = input("Choose an option: ").strip()
#         if choice == "1":
#             name = input("Name: ").strip()
#             email = input("Email: ").strip()
#             try:
#                 user = user_service.register(name, email)
#                 print(f"User registered: id={user.id}, name={user.name}, email={user.email}")
#             except Exception as exc:
#                 print(f"Could not register user: {exc}")

#         elif choice == "2":
#             try:
#                 user_id = int(input("User ID: ").strip())
#                 user = user_service.repository.get_by_id(user_id)
#                 if user:
#                     print(f"id={user.id}, name={user.name}, email={user.email}")
#                 else:
#                     print("User not found.")
#             except ValueError:
#                 print("User ID must be a number.")

#         elif choice=="3":
#             title=input("Media_title: ").strip()
#             media_type=input("media type:").strip()
#             genre=input("Genre:").strip()

#             try:
#                 media=media_service.create(title,media_type,genre)
#                 print(f"Media added:{media.id},"
#                       f"Title: {media.title},"
#                       f"Type:{media.media_type},"
#                       f"Genre={media.genre}")

#             except Exception as exc:
#                 print(f"Could not add media:{exc}")

#         elif choice=="4":
#             try:
#                 media_id = int(input("Media ID: ").strip())
#                 media = media_service.repository.get_by_id(media_id)

#                 if media:
#                     print(f"ID={media.id}, Title={media.title}")
#                 else:
#                     print("Media not found.")

#             except ValueError:
#                 print("Media ID must be a number.")

#         elif choice=="5":
#             try:
#                 user_id = int(input("Enter User ID: "))
#                 media_id = int(input("Enter Media ID: "))
#                 rating = float(input("Enter Rating (1-5): "))
#                 comment = input("Enter your review: ").strip()

#                 review = review_service.add_review(
#                         user_id,
#                         media_id,
#                         rating,
#                         comment
#                     )

#                 print("Review submitted successfully!")

#             except ValueError as exc:
#                 print(f"Invalid input: {exc}")

#             except Exception as exc:
#                 print(f"Could not submit review: {exc}")

#         elif choice=="6":
#             try:
#                 media_title = str(input("Media Title: ").strip())
#                 review=review_service.repository.get_by_id(media_title)
#                 if review:
#                     print(f"Name:{review.name},Title:{review.title},Rating:{review.rating},Comment{review.comment},Date:{review.created_at}")
#             except Exception as exc:
#                 print(f"Review not found{exc}")
                


#         elif choice == "7":
#             print_all_media(media_service)

#         elif choice == "8":
#             break
#         else:
#             print("Invalid option.")
