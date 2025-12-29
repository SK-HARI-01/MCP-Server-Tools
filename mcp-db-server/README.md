# MCP Database Server

## Project Description
The MCP Database Server is a Python-based project designed to manage and interact with databases. It includes functionality for both local and online database operations, as well as a main entry point for executing the server.

## Learning Experience
Through the creation of this tool, I have gained a deeper understanding of how the MCP server operates. This project has provided valuable insights into managing both local and online databases effectively.

## Project Structure
```
db_local.py       # Handles local database operations
db_online.py      # Handles online database operations
main.py           # Main entry point for the server
requirements.txt  # Python dependencies for the project
__pycache__/      # Compiled Python files (auto-generated)
```

## Requirements
- Python 3.8 or higher
- Ensure all dependencies listed in `requirements.txt` are installed.

   ```

## Database
This project uses Supabase as the database solution for online operations. Supabase is an open-source Firebase alternative that provides a powerful and scalable backend for applications. For local database operations, SQLite is used to provide lightweight, file-based database management.

## Execution Steps
1. Ensure that Supabase is properly set up and configured for your project.
2. Clone the repository to your local machine.
3. Navigate to the project directory.
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the MCP Database Server:
   ```bash
   uv run mcp install .\main.py
   ```

## Files
- **db_local.py**: Contains functions and classes for managing local databases.
- **db_online.py**: Contains functions and classes for managing online databases.
- **main.py**: The main script to start the server.
- **requirements.txt**: Lists all the Python dependencies required for the project.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request for any improvements or bug fixes.