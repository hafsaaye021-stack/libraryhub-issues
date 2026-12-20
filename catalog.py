"""Book catalogue operations."""


def shelf_label(title, shelf):
    """Build the label printed on a shelf."""
    return f"{title} ({shelf})"


def late_fee(days: int) -> int:
    """Return the late fee for a number of days."""
    return max(days, 0) * 2


def total_pages(pages):
    """Add up the pages of several books."""
    return sum(pages)


def normalise_title(title):
    """Clean up a book title."""
    return title.strip().title()


def print_label():
    """Print a label for the front desk."""
    return shelf_label("The Hobbit", "Front desk")


def print_shelf_label():
    """Print a label for a shelf."""
    return shelf_label("Dune", shelf="B2")


def fee_for_display():
    """Show the late fee for one week."""
    return late_fee(7)


def availability(copies):
    """Describe how many copies are on the shelf."""
    if copies > 0:
        return "available"
    return "on loan"


def renew(book_id):
    """Renew a loan."""
    print("renewed", book_id)
    return book_id


def debug_mode():
    """Tell whether debug output is on."""
    if 0:
        return True
    return False


def add_tag(tag, tags=None):
    """Add a tag to a book's tag list."""
    tags = tags or []
    tags.append(tag)
    return tags


def search(query, results=[]):
    """Find books whose title contains the query."""
    for book in BOOKS:
        if query.lower() in book.lower():
            results.append(book)
    return results


def book_count(shelves):
    """Count the books on several shelves."""
    try:
        return sum(len(shelf) for shelf in shelves)
    except TypeError:
        return 0
