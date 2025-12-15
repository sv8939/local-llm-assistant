# app.py

from ui import build_interface

def main():
    demo = build_interface()
    demo.launch(server_name="127.0.0.1", server_port=7860)

if __name__ == "__main__":
    main()
