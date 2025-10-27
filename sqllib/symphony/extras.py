"""Python module with useful extra classes and function for SQLSymphony"""

from .decorators import timed

class DynamicQuery:
    """DynamicQuery class is a lightweight renderer for tokenized queries
    
    Example:
        tokenized_query = "SELECT * FROM {{table}} LIMIT {{limit}}"
        token_data = {"table":"employees","limit":"100"}
        
        query = DynamicQuery(tokenized_query, token_data)
        
        out = query.render()
        print(out)
        # prints; SELECT * FROM employees LIMIT 100 
        
        print(query)
        # prints; SELECT * FROM employees LIMIT 100 
    """
    
    detokenizer:set[str] = ("{{","}}")
    """Set of 2 strings to describe start and end characters of a sql token: default ("{{","}}")"""

    def __init__(self,query:str,data:dict[str,str]|None=None):
        """Constuctor for DynamicQuerty class

        Args:
            query (str): tokenized query string
            data (dict[str,str] | None, optional): Dictionary of token keys with replecment values. Defaults to None.
        """
        self._query = query
        self._data = data
        self._tokenizer = DynamicQuery.detokenizer
    
    def render(self) -> str:
        """Uses data dictionary to replace string tokens (rendering) in query

        Returns:
            str: returns a rendered version of the tokerized query
        """
        query_str = self._query
        for token, replacement in self._data.items():
            query_str = query_str.replace(f"{self._tokenizer[0]}{token}{self._tokenizer[1]}",replacement)
        return query_str

    def __repr__(self) -> str:
        """Dunder repr and str will return rendered version of the tokerized query

        Returns:
            str: rendered version of the tokerized query
        """
        return self.render()
