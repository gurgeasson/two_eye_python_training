def contains_true(*values):
    results = []
    for v in values:
        if v == True:
            results.append(True)
        else:
            results.append(False)
    return results

if __name__ == "__main__":
    print(contains_true("horse", True, True, False))
