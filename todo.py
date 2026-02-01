import os
import webbrowser

def generate_html(tasks):
    # Ensure the templates folder exists
    os.makedirs("templates", exist_ok=True)

    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>To-Do List</title>
        <link rel="stylesheet" href="../static/style.css">
    </head>
    <body>
        <h1>My To-Do List</h1>
        <form>
            <input type="text" placeholder="Enter a task">
            <button type="submit">Add</button>
        </form>
        <ul>
    """
    for task in tasks:
        html_content += f"<li>{task}</li>"

    html_content += """
        </ul>
    </body>
    </html>
    """

    html_path = os.path.join("templates", "index.html")
    with open(html_path, "w") as f:
        f.write(html_content)

    # Open the HTML file in the browser
    full_path = os.path.abspath(html_path)
    webbrowser.open(f"file://{full_path}")

def main():
    tasks = ["Learn Python", "Build To-Do App", "Add to Portfolio"]
    generate_html(tasks)

if __name__ == "__main__":
    main()