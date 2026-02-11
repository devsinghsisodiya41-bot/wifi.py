import xml.etree.ElementTree as ET
import os
import glob

NAMESPACE = {'ns': 'http://www.microsoft.com/networking/WLAN/profile/v1'}

def analyze_xml(file_path):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()

        ssid = root.find(".//ns:name", NAMESPACE)
        auth = root.find(".//ns:authentication", NAMESPACE)
        encrypt = root.find(".//ns:encryption", NAMESPACE)
        key = root.find(".//ns:keyMaterial", NAMESPACE)

        print("\n--------------nks wifi password hacking application ------------------")
        print(f"Wi-Fi Name (SSID) : {ssid.text if ssid is not None else 'Unknown'}")
        print(f"Authentication   : {auth.text if auth is not None else 'Unknown'}")
        print(f"Encryption       : {encrypt.text if encrypt is not None else 'Unknown'}")

        if key is not None:
            print(f"Password         : {key.text}")
        else:
            print("Password         : Not stored / Protected")
        print("--------------------------------")

    except Exception as e:
        print(f"[ERROR] Failed to read {file_path}: {e}")

def main():
    print("=== WINDOWS Wi-Fi XML BULK ANALYZER ===")
    folder = input("Enter folder path containing Wi-Fi XML files: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("[ERROR] Invalid folder path")
        return

    xml_files = glob.glob(os.path.join(folder, "Wi-Fi-*.xml"))

    if not xml_files:
        print("[INFO] No Wi-Fi XML files found in this folder")
        return

    print(f"\n[INFO] Found {len(xml_files)} Wi-Fi profile(s)\n")

    for xml in xml_files:
        analyze_xml(xml)

    print("\n✔ All Wi-Fi profiles analyzed successfully")

if __name__ == "__main__":
    main()