from main import main

class TestMain:
    def test_run_main(self):
        assert main.__name__ == "main"
        assert main() == "Hello from pyest!"