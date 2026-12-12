"""Local structural checks; official Community Apps Validate/Scan is separate."""
from pathlib import Path
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
profile = ET.parse(root / "ca_profile.xml").getroot()
assert profile.tag == "CommunityApplications"
assert (profile.findtext("Profile") or "").strip()
assert "MIT License" in (root / "LICENSE").read_text()
assert sorted(p.name for p in (root / "templates").glob("*.xml")) == ["paywarr.xml"]
cases = [
    ("templates/paywarr.xml", "Paywarr", "ghcr.io/lolles1911/paywarr:latest", "8095", "paywarr", "paymenter"),
    ("examples/paywarr-beta.xml.example", "Paywarr-Beta", "ghcr.io/paywarr/paywarr:beta", "8096", "paywarr-beta", "paywarr_beta"),
    ("examples/paywarr-dev.xml.example", "Paywarr-Dev", "ghcr.io/paywarr/paywarr:dev", "8097", "paywarr-dev", "paywarr_dev"),
]
for path, name, image, port, appdata, db in cases:
    t = ET.parse(root / path).getroot()
    assert t.tag == "Container" and t.get("version") == "2", path
    for field in ("Name", "Repository", "Registry", "Network", "Overview", "Support", "Project", "Icon", "WebUI", "Category"):
        assert (t.findtext(field) or "").strip(), (path, field)
    assert t.findtext("Name") == name
    assert t.findtext("Repository") == image
    assert t.findtext("Network") == "bridge"
    assert t.findtext("Privileged") == "false"
    configs = {c.get("Target"): c for c in t.findall("Config")}
    for target, value in {
        "80": port,
        "/app/var": f"/mnt/user/appdata/{appdata}/var",
        "/app/storage/app/public": f"/mnt/user/appdata/{appdata}/public",
        "/app/storage/logs": f"/mnt/user/appdata/{appdata}/logs",
        "DB_DATABASE": db, "DB_USERNAME": db,
    }.items():
        assert configs[target].get("Default") == value, (path, target)
        assert configs[target].text == value, (path, target)
    assert configs["DB_PASSWORD"].get("Mask") == "true"
    for target in ("DB_PASSWORD", "DB_HOST", "APP_URL"):
        assert not configs[target].get("Default") and not configs[target].text, (path, target)
    if name == "Paywarr":
        assert t.findtext("TemplateURL") == "https://raw.githubusercontent.com/paywarr/Paywarr-Unraid/main/templates/paywarr.xml"
        assert t.findtext("Beta") != "true"
    else:
        assert t.findtext("Beta") == "true"
    print(f"PASS {path}: structure, image, port, isolated data paths")
print("Local template checks passed; official portal validation remains required.")
