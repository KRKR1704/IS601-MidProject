#Author: Roopesh Kumar Reddy Kaipa
#Date: 10/24/2025
import importlib
import sys
import builtins


def test_repl_colorama_import_fallback(monkeypatch, tmp_path):
    """
    Simulate ImportError when importing colorama so the fallback DummyColor and DummyStyle
    are defined. We reload the module under a patched __import__ that raises ImportError
    for 'colorama'. This ensures the except block in `app.calculator_repl` is executed
    and covered by tests.
    """
    real_import = builtins.__import__

    def fake_import(name, globals=None, locals=None, fromlist=(), level=0):
        if name == 'colorama' or name.startswith('colorama.'):
            raise ImportError("No module named colorama (simulated)")
        return real_import(name, globals, locals, fromlist, level)

    # Ensure module is unloaded so reload will execute top-level imports
    monkeypatch.setattr(builtins, '__import__', fake_import)
    if 'app.calculator_repl' in sys.modules:
        del sys.modules['app.calculator_repl']

    try:
        import app.calculator_repl as repl_mod
        # The module should have Fore and Style attributes, provided by the fallback
        assert hasattr(repl_mod, 'Fore')
        assert hasattr(repl_mod, 'Style')
        # Dummy colors should have attributes used in code
        assert hasattr(repl_mod.Fore, 'GREEN')
        assert hasattr(repl_mod.Fore, 'RED')
    finally:
        # restore import and reload original module to not affect other tests
        monkeypatch.setattr(builtins, '__import__', real_import)
        if 'app.calculator_repl' in sys.modules:
            del sys.modules['app.calculator_repl']
        importlib.import_module('app.calculator_repl')
