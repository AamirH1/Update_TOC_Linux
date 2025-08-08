import subprocess
import os

def update_toc_in_docx(docx_filepath):
    """
    Updates the Table of Contents in a DOCX file using a LibreOffice macro.

    This function should be called after the initial DOCX file has been generated.
    It uses a headless LibreOffice instance to run a macro that refreshes all
    fields (including the TOC) and saves the document.

    Args:
        docx_filepath (str): The absolute or relative path to the DOCX file.

    Returns:
        bool: True if the update was successful, False otherwise.
    """
    # Check if the file exists before calling LibreOffice.
    if not os.path.exists(docx_filepath):
        print(f"Error: Input file not found at '{os.path.abspath(docx_filepath)}'. Please check the path.")
        return False

    print(f"Updating the Table of Contents for: {docx_filepath}")

    # This is the command that will be executed on your Linux server.
    # It opens the file, runs the macro, and then exits.
    # Make sure the path to your macro is correct.
    # 'Standard.Module1.UpdateTocAndSave' is the default location.
    # The file path argument is wrapped in quotes to handle paths with spaces.
    abs_path = os.path.abspath(docx_filepath)

    command = [
        "libreoffice",
        "--headless",
        "--norestore",
        f'macro:///Standard.Module1.UpdateTocAndSave("{abs_path}")',
    ]

    try:
        # Execute the command
        subprocess.run(
            command,
            check=True,  # This will raise an exception if the command fails
            capture_output=True,
            text=True,
            timeout=120,  # Add a timeout (in seconds) to prevent it from hanging
        )
        print("Successfully updated the Table of Contents.")
        return True

    except FileNotFoundError:
        print("Error: 'libreoffice' command not found.")
        print("Please ensure LibreOffice is installed and in your system's PATH.")
        return False

    except subprocess.CalledProcessError as e:
        print("Error updating Table of Contents with LibreOffice.")
        print(f"Return code: {e.returncode}")
        print("stdout:", e.stdout)
        print("stderr:", e.stderr)
        return False

    except subprocess.TimeoutExpired:
        print("Error: LibreOffice command timed out.")
        return False

if __name__ == "__main__":
    # This is an example of how to use the function.
    # In your actual workflow, you would import this function and call it
    # after your script has generated the initial DOCX file.
    file_to_process = "/path/to/your/generated_document.docx"

    if update_toc_in_docx(file_to_process):
        print("Document processing complete.")
    else:
        print("Document processing failed.")
        # In a real application, you might want to exit or raise an exception here.
