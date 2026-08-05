import shutil
import subprocess
TOOLS = {
    "subfinder": {
    "command": "subfinder",
    "github": "https://github.com/projectdiscovery/subfinder",
    "install": [
        "go",
        "install",
        "-v",
        "github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest"
    ]
},

"knockpy": {
    "command": "knockpy",
    "github": "https://github.com/guelfoweb/knockpy",
    "install": [
        "python3",
        "-m",
        "pip",
        "install",
        "knockpy"
    ]
},

"findomain": {
    "command": "findomain",
    "github": "https://github.com/Findomain/Findomain",
    "install": [
        "bash",
        "-c",
        "curl -LO https://github.com/Findomain/Findomain/releases/latest/download/findomain-linux.zip && unzip -o findomain-linux.zip && chmod +x findomain && sudo mv findomain /usr/local/bin/"
    ]
},

"theharvester": {
    "command": "theHarvester",
    "github": "https://github.com/laramies/theHarvester",
    "install": [
        "python3",
        "-m",
        "pip",
        "install",
        "theHarvester"
    ]
},

"oneforall": {
    "command": "oneforall",
    "github": "https://github.com/shmilylty/OneForAll",
    "install": [
        "git",
        "clone",
        "https://github.com/shmilylty/OneForAll.git"
    ]
},

"amass": {
    "command": "amass",
    "github": "https://github.com/owasp-amass/amass",
    "install": [
        "sudo",
        "apt",
        "install",
        "-y",
        "amass"
    ]
},

"alterx": {
    "command": "alterx",
    "github": "https://github.com/projectdiscovery/alterx",
    "install": [
        "go",
        "install",
        "-v",
        "github.com/projectdiscovery/alterx/cmd/alterx@latest"
    ]
},

"puredns": {
    "command": "puredns",
    "github": "https://github.com/d3mondev/puredns",
    "install": [
        "go",
        "install",
        "-v",
        "github.com/d3mondev/puredns/v2@latest"
    ]
},

"httpx": {
    "command": "httpx",
    "github": "https://github.com/projectdiscovery/httpx",
    "install": [
        "go",
        "install",
        "-v",
        "github.com/projectdiscovery/httpx/cmd/httpx@latest"
    ]
},

"naabu": {
    "command": "naabu",
    "github": "https://github.com/projectdiscovery/naabu",
    "install": [
        "go",
        "install",
        "-v",
        "github.com/projectdiscovery/naabu/v2/cmd/naabu@latest"
    ]
},  
"cmseek": {
    "command": "cmseek",
    "github": "https://github.com/Tuhinshubhra/CMSeeK",
    "install": [
        [
            "git",
            "clone",
            "https://github.com/Tuhinshubhra/CMSeeK.git"
        ]
    ]
},

"gau": {
    "command": "gau",
    "github": "https://github.com/lc/gau",
    "install": [
        [
            "go",
            "install",
            "-v",
            "github.com/lc/gau/v2/cmd/gau@latest"
        ]
    ]
},

"hakrawler": {
    "command": "hakrawler",
    "github": "https://github.com/hakluke/hakrawler",
    "install": [
        [
            "go",
            "install",
            "-v",
            "github.com/hakluke/hakrawler@latest"
        ]
    ]
},

"waybackurls": {
    "command": "waybackurls",
    "github": "https://github.com/tomnomnom/waybackurls",
    "install": [
        [
            "go",
            "install",
            "github.com/tomnomnom/waybackurls@latest"
        ]
    ]
},

"katana": {
    "command": "katana",
    "github": "https://github.com/projectdiscovery/katana",
    "install": [
        [
            "go",
            "install",
            "-v",
            "github.com/projectdiscovery/katana/cmd/katana@latest"
        ]
    ]
},

"cariddi": {
    "command": "cariddi",
    "github": "https://github.com/edoardottt/cariddi",
    "install": [
        [
            "go",
            "install",
            "github.com/edoardottt/cariddi/cmd/cariddi@latest"
        ]
    ]
},

"paramspider": {
    "command": "paramspider",
    "github": "https://github.com/devanshbatham/ParamSpider",
    "install": [
        [
            "git",
            "clone",
            "https://github.com/devanshbatham/ParamSpider.git"
        ]
    ]
},

"uro": {
    "command": "uro",
    "github": "https://github.com/s0md3v/uro",
    "install": [
        [
            "python3",
            "-m",
            "pip",
            "install",
            "uro"
        ]
    ]
},

"arjun": {
    "command": "arjun",
    "github": "https://github.com/s0md3v/Arjun",
    "install": [
        [
            "python3",
            "-m",
            "pip",
            "install",
            "arjun"
        ]
    ]
},

"dirsearch": {
    "command": "dirsearch",
    "github": "https://github.com/maurosoria/dirsearch",
    "install": [
        [
            "git",
            "clone",
            "https://github.com/maurosoria/dirsearch.git"
        ]
    ]
},
"feroxbuster": {
    "command": "feroxbuster",
    "github": "https://github.com/epi052/feroxbuster",
    "install": [
        [
            "cargo",
            "install",
            "feroxbuster"
        ]
    ]
},

"nuclei": {
    "command": "nuclei",
    "github": "https://github.com/projectdiscovery/nuclei",
    "install": [
        [
            "go",
            "install",
            "-v",
            "github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest"
        ]
    ]
},

"nuclei-templates": {
    "command": "nuclei-templates",
    "github": "https://github.com/projectdiscovery/nuclei-templates",
    "install": [
        [
            "nuclei",
            "-update-templates"
        ]
    ]
},

"interactsh-client": {
    "command": "interactsh-client",
    "github": "https://github.com/projectdiscovery/interactsh",
    "install": [
        [
            "go",
            "install",
            "-v",
            "github.com/projectdiscovery/interactsh/cmd/interactsh-client@latest"
        ]
    ]
},

"qsreplace": {
    "command": "qsreplace",
    "github": "https://github.com/tomnomnom/qsreplace",
    "install": [
        [
            "go",
            "install",
            "github.com/tomnomnom/qsreplace@latest"
        ]
    ]
},

"notify": {
    "command": "notify",
    "github": "https://github.com/projectdiscovery/notify",
    "install": [
        [
            "go",
            "install",
            "-v",
            "github.com/projectdiscovery/notify/cmd/notify@latest"
        ]
    ]
},  
}
def is_installed(command):
    return shutil.which(command) is not None
def show_tools():

    print()

    for tool, info in TOOLS.items():

        status = "✓ Installed" if is_installed(info["command"]) else "✗ Not Installed"

        print("=" * 60)
        print(f"Tool    : {tool}")
        print(f"Status  : {status}")
        print(f"Command : {info['command']}")
def install_missing_tools():

    installed = 0
    skipped = 0
    failed = 0

    print("\nChecking tools...")
    print("=" * 50)

    for tool_name, tool in TOOLS.items():

        print(f"\n[{installed + skipped + failed + 1}/{len(TOOLS)}] {tool_name}")

        if is_installed(tool["command"]):
            print("✓ Already installed")
            skipped += 1
            continue

        print("Installing...")

        success = install_tool(tool_name)

        if success:
            installed += 1
        else:
            failed += 1

    print("\n" + "=" * 50)
    print("Installation Complete")
    print("=" * 50)

    print(f"Installed : {installed}")
    print(f"Skipped    : {skipped}")
    print(f"Failed     : {failed}")
def install_tool(tool_name):

    tool = TOOLS[tool_name]

    print(f"\nInstalling {tool_name}...")
    print("-" * 50)

    try:

        install = tool["install"]

        # Support both formats
        if install and isinstance(install[0], str):
            install = [install]

        for command in install:

            print("$", " ".join(command))

            result = subprocess.run(command)

            if result.returncode != 0:
                print("\n✗ Command failed!")
                return False

        print(f"\n✓ {tool_name} installed successfully!")
        return True

    except FileNotFoundError:
        print("\n✗ Required program not found.")
        return False

    except Exception as e:
        print(f"\n✗ {e}")
        return False
def install_single_tool():

    tool_name = input("\nEnter tool name: ").strip().lower()

    if tool_name in TOOLS:
        install_tool(tool_name)
    else:
        print("\nTool not found.")                     
def main():

    while True:

        print("=" * 40)
        print("Cybersecurity Toolkit Manager")
        print("=" * 40)

        print("\n1. Check Installed Tools")
        print("2. Install Missing Tools")
        print("3. Update Installed Tools")
        print("4. Install Single Tool")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ")

        if choice == "1":
            show_tools()

        elif choice == "2":
            install_missing_tools()

        elif choice == "3":
            print("Coming soon...")

        elif choice == "4":
            install_single_tool()

        elif choice == "5":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid option!")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()