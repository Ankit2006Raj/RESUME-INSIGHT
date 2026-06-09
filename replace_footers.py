import os
import re

template_dir = '/Users/ankitraj/Desktop/RESUME-INSIGHT/templates'
include_stmt = "    {% include 'footer.html' %}"

# Matches <!-- Footer --> or <!-- FOOTER SECTION... up to </footer>
footer_pattern = re.compile(r'(\s*)<!--\s*Footer.*?(?:</nav>|</footer>|</div>\s*</footer>).*?</script>|(\s*)<!--\s*FOOTER SECTION.*?</footer>|(\s*)<!-- Footer -->.*?</footer>', re.DOTALL | re.IGNORECASE)

# Or better yet, we can do simpler replacements because we know the exact strings or we can just find </footer> and the comment before it.
for filename in os.listdir(template_dir):
    if not filename.endswith('.html') or filename == 'footer.html' or filename == 'navbar.html':
        continue
        
    filepath = os.path.join(template_dir, filename)
    with open(filepath, 'r') as f:
        content = f.read()

    # Generic replace: find the start comment, and the closing footer tag
    new_content = re.sub(
        r'([ \t]*)<!--\s*(?:Footer|FOOTER SECTION).*?-->.*?</footer\s*>', 
        r'\1{% include "footer.html" %}', 
        content, 
        flags=re.DOTALL | re.IGNORECASE
    )

    if new_content != content:
        with open(filepath, 'w') as f:
            f.write(new_content)
        print(f"Updated {filename}")
    else:
        print(f"Skipped {filename} (no match found)")

