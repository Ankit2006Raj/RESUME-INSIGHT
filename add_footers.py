import os
import re

template_dir = '/Users/ankitraj/Desktop/RESUME-INSIGHT/templates'
include_stmt = "\n    <!-- Shared Footer -->\n    {% include 'footer.html' %}\n</body>"

files_to_update = ['profile.html', 'documentation.html', 'admin.html', 'tools.html', 'reports.html']

for filename in files_to_update:
    filepath = os.path.join(template_dir, filename)
    if not os.path.exists(filepath):
        continue
    with open(filepath, 'r') as f:
        content = f.read()

    # Generic replace: find </body> and replace it
    if "footer.html" not in content:
        new_content = re.sub(
            r'</body>', 
            include_stmt, 
            content, 
            flags=re.IGNORECASE
        )

        if new_content != content:
            with open(filepath, 'w') as f:
                f.write(new_content)
            print(f"Updated {filename}")
        else:
            print(f"Skipped {filename} (no match found)")

