"""A small utility used to demonstrate coverage of a script entry point."""


def process(data):
    repeat_count = 2
    return data * repeat_count


if __name__ == "__main__":  # pragma: no cover
    print(process(21))
