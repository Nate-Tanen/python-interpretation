class Token:
    def __init__(self, type, lexeme, literal, line):
        self.type = type
        self.lexeme = lexeme
        self.literal = literal
        self.line = line

    def toString(self):
        return f"Type: {self.type} Lexeme: {self.lexeme} Literal: {self.literal} Line: {self.line}"

