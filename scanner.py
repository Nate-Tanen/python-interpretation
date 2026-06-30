from token import Token
from tokentype import TokenType
import error

#look into scoping of using class attrivutes and methods in other class methods, may need to add some 'self' or the like
#   so resolution was 1. every method needs self, 2. every method calling another method must use self.other_method, 3. class attributes are Scanner.attribute, object ones are self.attribute


class Scanner:
    def __init__(self, source):
        self.source = source
        self.tokens = []
        self.start = 0
        self.current = 0
        self.line = 1

    def scanTokens(self):
        while not self.isAtEnd():
            self.start = self.current
            self.scanToken()
        
        self.tokens.append(Token(TokenType.EOF, "", None, self.line))
        return self.tokens
    
    def scanToken(self):
        c = self.advance()
        if c == "(":
            self.addToken(TokenType.LEFT_PAREN)
            return
        elif c == ")":
            self.addToken(TokenType.RIGHT_PAREN)
            return
        elif c == "{":
            self.addToken(TokenType.LEFT_BRACE)
            return
        elif c == "}":
            self.addToken(TokenType.RIGHT_BRACE)
            return
        elif c == ",":
            self.addToken(TokenType.COMMA)
            return
        elif c == ".":
            self.addToken(TokenType.DOT)
            return
        elif c == "-":
            self.addToken(TokenType.MINUS)
            return
        elif c == "+":
            self.addToken(TokenType.PLUS)
            return
        elif c == ";":
            self.addToken(TokenType.SEMICOLON)
            return
        elif c == "*":
            self.addToken(TokenType.STAR)
            return
        elif c == '!':
            self.addToken(TokenType.BANG_EQUAL if self.match('=') else TokenType.BANG)
            return
        elif c == '=':
            self.addToken(TokenType.EQUAL_EQUAL if self.match('=') else TokenType.EQUAL)
            return
        elif c == '<':
            self.addToken(TokenType.LESS_EQUAL if self.match('=') else TokenType.LESS)
            return
        elif c == '>':
            self.addToken(TokenType.GREATER_EQUAL if self.match('=') else TokenType.GREATER)
            return
        elif c == "/":
            if self.match('/'):
                while (self.peek() != '\n' and not self.isAtEnd()):
                    self.advance()
            else:
                self.addToken(TokenType.SLASH)
            return
        elif c == " " or c == "\r" or c=="\t":
            return
        elif c == "\n":
            self.line += 1
            return
        elif c == '"':
            self.string()
            return
        elif self.isDigit(c):
            self.number()
            return
        elif self.isAlpha(c):
            self.identifier()
            return
        else:
            error.error(self.line, 'Unexpected character.')
    
    def identifier(self):
        while self.isAlphaNumeric(self.peek()):
            self.advance()
        
        text = self.source[self.start : self.current]
        kind = Scanner.keywords.get(text, TokenType.IDENTIFIER)
        self.addToken(kind)
    
    def number(self):
        while self.isDigit(self.peek()):
            self.advance()
        
        if self.peek() == "." and self.isDigit(self.peekNext()):
            self.advance()
            while self.isDigit(self.peek()):
                self.advance()
        
        self.addToken(TokenType.NUMBER, float(self.source[self.start : self.current]))
    
    def string(self):
        while (self.peek() != '"' and not self.isAtEnd()):
            if self.peek() == '\n':
                self.line += 1
            self.advance()

        if self.isAtEnd():
            error.error(self.line, "Unterminated string.") 
            return
            
        self.advance()

        value = self.source[self.start + 1 : self.current - 1]
        self.addToken(TokenType.STRING, value)
        
    def match(self, expected):
        if self.isAtEnd() or self.source[self.current] != expected:
            return False
        else:
            self.current += 1
            return True

    def peek(self):
        return '\0' if self.isAtEnd() else self.source[self.current]
    
    def peekNext(self):
        return '\0' if (self.current + 1 >= len(self.source)) else self.source[self.current + 1]
    
    def isAlpha(self, c):
        return bool(('a' <= c <= 'z') or ('A' <= c <= 'Z') or c=='_')
    
    def isDigit(self, c):
        return True if c in '0123456789' else False
    
    def isAlphaNumeric(self, c):
        return bool(self.isAlpha(c) or self.isDigit(c))

    def isAtEnd(self, ):
        return self.current >= len(self.source)
    
    def advance(self, ):
        self.current += 1
        return self.source[self.current - 1]

    def addToken(self, type, literal = None):
        text = self.source[self.start : self.current]
        self.tokens.append(Token(type, text, literal, self.line))
    
    keywords = {
        'and': TokenType.AND,
        'class': TokenType.CLASS,
        'else': TokenType.ELSE,
        'false': TokenType.FALSE,
        'for': TokenType.FOR,
        'fun': TokenType.FUN,
        'if': TokenType.IF,
        'nil': TokenType.NIL,
        'or': TokenType.OR,
        'print': TokenType.PRINT,
        'return': TokenType.RETURN,
        'super': TokenType.SUPER,
        'this': TokenType.THIS,
        'true': TokenType.TRUE,
        'var': TokenType.VAR,
        'while': TokenType.WHILE
    }

