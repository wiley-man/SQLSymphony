"""Decorators module is a list of useful decorators for SQLSymphony"""
import functools

def singleton(cls:object) -> callable:
    """Decorator that returns a factory function that converts a class into a singleton instance"""
    instances = {}

    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return get_instance

def timed(func: callable) -> callable:
    """Decorator that display a function's performance in swconds at after callable at runtime"""
    
    @functools.wraps(func)
    def wrapper(*args, **kargs):
        import time
        start_ts = time.perf_counter()
        val = func(*args, **kargs)
        print(f"{func.__name__}() took {(time.perf_counter()-start_ts):.4f} seconds")
        return val

    return wrapper
