def main():
    try:
        parsing()
    except parsing_error:
        raise parsing_error()
