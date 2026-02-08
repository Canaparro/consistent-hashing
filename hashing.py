import hashlib


def int_hash(string: str) -> int:
    """
    Maps a string to an integer using SHA-1 hashing. The resulting hash value is converted to an integer using base 16.

    :param string:
    :return int:
    """
    hash_value = hashlib.sha1(string.encode('utf-8'))
    return int(hash_value.hexdigest(), 16)
