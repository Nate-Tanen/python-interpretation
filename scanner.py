from token import Token
from tokentype import TokenType


class Scanner:
    def __init__(self, source):
        self.source = source
        self.tokens = []
        self.start = 0
        self.current = 0
        self.line = 1


    def scanTokens():
        while not isAtEnd():
            self.start = self.current
            scanToken()
        
        self.tokens.append(Token(EOF, "", None, self.line))
    
    def scanToken():
        c = advance()
        if c == "(":
            addToken(TokenType.LEFT_PAREN)
            return
        if c == ")":
            addToken(TokenType.RIGHT_PAREN)
            return
        if c == "{":
            addToken(TokenType.LEFT_BRACE)
            return
        if c == "}":
            addToken(TokenType.RIGHT_BRACE)
            return
        if c == ",":
            addToken(TokenType.COMMA)
            return
        if c == ".":
            addToken(TokenType.DOT)
            return
        if c == "-":
            addToken(TokenType.MINUS)
            return
        if c == "+":
            addToken(TokenType.PLUS)
            return
        if c == ";":
            addToken(TokenType.SEMICOLON)
            return
        if c == "*":
            addToken(TokenType.STAR)
            return
        else:

    
    def isAtEnd():
        return self.current >= len(self.source)
    
    def advance():
        self.current += 1
        return self.source[self.current - 1]

    def addToken(type, literal = None):
        text = self.source[start, current]
        self.tokens.append(Token(type, text, literal, self.line))

