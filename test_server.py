import threading
import urllib.error
import urllib.request
from http.server import HTTPServer

from server import Handler


def make_server():
    return HTTPServer(("127.0.0.1", 0), Handler)


def test_health_returns_200():
    server = make_server()
    port = server.server_address[1]
    t = threading.Thread(target=server.handle_request)
    t.start()

    with urllib.request.urlopen(f"http://127.0.0.1:{port}/health") as resp:
        assert resp.status == 200

    t.join()
    server.server_close()


def test_unknown_path_returns_404():
    server = make_server()
    port = server.server_address[1]
    t = threading.Thread(target=server.handle_request)
    t.start()

    try:
        urllib.request.urlopen(f"http://127.0.0.1:{port}/not-found")
        assert False, "Expected 404"
    except urllib.error.HTTPError as e:
        assert e.code == 404
    finally:
        t.join()
        server.server_close()
