hadError = True

def error(line, message):
    report(line, "", message)

def report(line, where, message):
    print(f"[line {line}] Error {where}: {message}")
    global hadError
    hadError = True