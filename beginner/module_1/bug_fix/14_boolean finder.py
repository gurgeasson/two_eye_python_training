def contains_true(*values):
    for v in values:
        if v == True:
            return True
    return False

if __name__ == "__main__":
    print(contains_true("horse", True, True, False))
