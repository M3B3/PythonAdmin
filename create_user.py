import subprocess
import pwd
from pathlib import Path

print("Creating test_user")

# initialize some variables
username = "test_user"
password = "test123"
directory_path = Path("/home") / username


# function to check if user already exists
def user_exists(username):
    try:
        pwd.getpwnam(username)
        return True
    except KeyError:
        return False


# check if user already exists, if not create new user with home directory
if not user_exists(username):
    subprocess.run([
        "sudo",
        "useradd",
        "-m",
        "-s",
        "/bin/bash",
        username
    ], check=True)
    print("Created test_user")
else:
    print("test_user already exists")

# check if user home exists, if not create it
if not directory_path.exists():
    directory_path.mkdir()
    print("Directory does not exist - created it")
else:
    print("Directory exists")

# grant permissions and ownership of home directory to new user
subprocess.run([
    "sudo",
    "chown",
    "-R",
    f"{username}:{username}",
    f"/home/{username}"
], check=True)
subprocess.run([
    "sudo",
    "chmod",
    "755",
    f"/home/{username}"],
    check=True)

print("Granted rights to test_user")

# set password for new user
subprocess.run(
    ["sudo", "chpasswd"],
    input=f"{username}:{password}",
    text=True,
    check=True
)
print("Setup password for test_user")
