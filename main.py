import sys
import error
from scanner import Scanner

def main():
    argv = sys.argv
    num_args = len(argv)
    if num_args > 2:
        print("Usage: pylox [script]")
        sys.exit(64)
    elif num_args == 2:
        runFile(argv[1])
    else:
        runPrompt()

def runFile(path):
    with open(path, 'r') as f:
        bytes = f.read()
    run(bytes)
    if error.hadError:
        sys.exit(65)

def runPrompt():
    #possibly add EOF error support with a try/except for ending REPL support
    while True:
        line = input("> ")
        if line == None:
            break
        else:
            run(line)
            error.hadError = False

def run(source):
    scanner = Scanner(source)
    tokens = scanner.scanTokens()

    for token in tokens:
        print(token.toString())

    

if __name__ == "__main__":
    main()