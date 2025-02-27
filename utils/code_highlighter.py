from pygments import highlight
from pygments.lexers import get_lexer_by_name
from pygments.formatters import HtmlFormatter

def highlight_code(code: str, language: str) -> str:
    """
    Highlight code using Pygments
    """
    lexer = get_lexer_by_name(language)
    formatter = HtmlFormatter(style="monokai")
    return highlight(code, lexer, formatter)
