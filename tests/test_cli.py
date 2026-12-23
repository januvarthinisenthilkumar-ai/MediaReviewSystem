"""CLI parser tests."""

from app.cli.commands import build_parser


def test_bulk_review_arguments():
    parser = build_parser()
    args = parser.parse_args([
        "bulk-review",
        "--file",
        "reviews.csv",
        "--user-id",
        "1",
    ])

    assert args.command == "bulk-review"
    assert args.file == "reviews.csv"
    assert args.user_id == 1


def test_add_review_arguments():
    parser = build_parser()
    args = parser.parse_args([
        "add-review",
        "--user-id",
        "1",
        "--media-id",
        "10",
        "--rating",
        "5",
        "--comment",
        "Excellent",
    ])

    assert args.command == "add-review"
    assert args.user_id == 1
    assert args.media_id == 10
    assert args.rating == 5
    assert args.comment == "Excellent"


def test_favorite_arguments():
    parser = build_parser()
    args = parser.parse_args([
        "favorite",
        "--user-id",
        "1",
        "--media-id",
        "10",
    ])

    assert args.command == "favorite"
    assert args.user_id == 1
    assert args.media_id == 10


def test_notification_argument():
    parser = build_parser()
    args = parser.parse_args(["--notification", "10"])

    assert args.notification == 10
