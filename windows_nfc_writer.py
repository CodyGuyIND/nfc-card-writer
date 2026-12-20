#!/usr/bin/env python3
"""
NFC Review Card Writer — Windows / Mac / Linux desktop version.

Writes a URL (Google review, WhatsApp, website) or text to a blank NFC
card (NTAG213/215) using a USB NFC reader such as the ACR122U.

HARDWARE NEEDED: a USB NFC reader (ACR122U or similar). A normal
Windows/Mac laptop cannot write NFC cards by itself — it has no NFC
writer hardware. Plug the reader in, put the card on it, run this.

Setup:
    pip install nfcpy
    # Windows: install the ACR122U driver from ACS if Windows does not
    # pick it up automatically. Close any other NFC software first.

Usage:
    python windows_nfc_writer.py --place-id ChIJN1t_tDeuEmsRUsoyG83frY4
    python windows_nfc_writer.py --url https://g.page/r/xxxx/review
    python windows_nfc_writer.py --whatsapp 919876543210 --message "Hello!"
    python windows_nfc_writer.py --website https://yourshop.in
    python windows_nfc_writer.py --text "Wi-Fi password: shop1234"
    python windows_nfc_writer.py --read
    python windows_nfc_writer.py            # interactive menu

Free open-source tool by CodyGuyIND — https://github.com/CodyGuyIND
Support via GitHub Sponsors: https://github.com/sponsors/CodyGuyIND
"""
import argparse
import sys
import urllib.parse

try:
    import nfc
    import nfc.ndef
except ImportError:
    print("nfcpy nahi mila. Pehle install karo:\n    pip install nfcpy")
    sys.exit(1)


def review_url(place_id):
    return "https://search.google.com/local/writereview?placeid=" + urllib.parse.quote(place_id.strip())


def whatsapp_url(number, message=""):
    num = "".join(c for c in number if c.isdigit())
    url = "https://wa.me/" + num
    if message:
        url += "?text=" + urllib.parse.quote(message)
    return url


def build_record(args):
    """Return an nfc.ndef record, or None for read mode."""
    if args.place_id:
        return nfc.ndef.UriRecord(review_url(args.place_id))
    if args.url:
        return nfc.ndef.UriRecord(args.url.strip())
    if args.whatsapp:
        return nfc.ndef.UriRecord(whatsapp_url(args.whatsapp, args.message or ""))
    if args.website:
        url = args.website.strip()
        if not url.lower().startswith("http"):
            url = "https://" + url
        return nfc.ndef.UriRecord(url)
    if args.text:
        return nfc.ndef.TextRecord(args.text, language="en", encoding="UTF-8")
    return None


def interactive():
    print("NFC Card Writer")
    print("1. Google Review (Place ID se)")
    print("2. Google Review / koi bhi URL")
    print("3. WhatsApp")
    print("4. Website")
    print("5. Text")
    print("6. Card padho (Read)")
    choice = input("Choice (1-6): ").strip()
    ns = argparse.Namespace(place_id=None, url=None, whatsapp=None, message=None,
                              website=None, text=None, read=False)
    if choice == "1":
        ns.place_id = input("Google Place ID: ").strip()
    elif choice == "2":
        ns.url = input("URL: ").strip()
    elif choice == "3":
        ns.whatsapp = input("WhatsApp number (country code ke saath): ").strip()
        ns.message = input("Pehla message (optional): ").strip()
    elif choice == "4":
        ns.website = input("Website URL: ").strip()
    elif choice == "5":
        ns.text = input("Text: ").strip()
    elif choice == "6":
        ns.read = True
    else:
        print("Galat choice.")
        sys.exit(1)
    return ns


def write_card(clf, record):
    print("\nBlank NFC card ko USB reader par rakho… (Ctrl+C = cancel)")
    while True:
        tag = clf.connect(rdwr={"on-connect": lambda tag: False})
        if tag is None:
            continue
        print("Card mila:", tag)
        if tag.ndef is None:
            print("❌ Ye card NDEF support nahi karta. NTAG213/215 blank card use karo.")
            return False
        if not tag.ndef.is_writeable:
            print("❌ Card read-only / lock hai. Dusra blank card use karo.")
            return False
        message = nfc.ndef.Message(record)
        size = len(message.to_buffer())
        if size > tag.ndef.capacity:
            print(f"❌ Link card ke liye bada hai ({size} bytes, capacity {tag.ndef.capacity}). "
                  "Chhota link ya NTAG215 card use karo.")
            return False
        try:
            tag.ndef.message = message
        except Exception as e:  # nfcpy raises various errors on removal etc.
            print("❌ Likhna fail:", e)
            print("Card reader par sahi se rakhkar dobara try karo.")
            return False
        print("✅ Card likh gaya!")
        print("Ab phone se tap karke test karo.")
        return True


def read_card(clf):
    print("\nCard ko USB reader par rakho… (Ctrl+C = cancel)")
    while True:
        tag = clf.connect(rdwr={"on-connect": lambda tag: False})
        if tag is None:
            continue
        print("Card mila:", tag)
        if tag.ndef is None or tag.ndef.message is None:
            print("Card khaali hai — kuch likha nahi hai.")
            return True
        for record in tag.ndef.message.records:
            print("•", record.type, ":", record)
            uri = getattr(record, "uri", None)
            if uri:
                print("   URL:", uri)
            text = getattr(record, "text", None)
            if text:
                print("   TEXT:", text)
        print(f"Capacity: {tag.ndef.capacity} bytes · "
              f"{'Writable' if tag.ndef.is_writeable else 'Read-only'}")
        return True


def main():
    parser = argparse.ArgumentParser(
        description="Write Google review / WhatsApp / website link to a blank NFC card "
                    "using a USB NFC reader (ACR122U).")
    parser.add_argument("--place-id", help="Google Place ID -> review link banega")
    parser.add_argument("--url", help="Seedha URL (review link bhi chalega)")
    parser.add_argument("--whatsapp", help="WhatsApp number, country code ke saath")
    parser.add_argument("--message", help="WhatsApp pehla message (optional)")
    parser.add_argument("--website", help="Website URL")
    parser.add_argument("--text", help="Plain text record")
    parser.add_argument("--read", action="store_true", help="Card padho, likho mat")
    args = parser.parse_args()

    if not any([args.place_id, args.url, args.whatsapp, args.website, args.text, args.read]):
        args = interactive()

    record = None if args.read else build_record(args)
    if not args.read and record is None:
        print("Kuch likhne ko nahi mila. --help dekho.")
        return 1
    if record is not None:
        print("Card me jayega:", getattr(record, "uri", None) or getattr(record, "text", record))

    try:
        clf = nfc.ContactlessFrontend("usb")
    except Exception as e:
        print("❌ USB NFC reader nahi mila:", e)
        print("\nCheck karo:")
        print("1. ACR122U (ya dusra USB NFC reader) plug kiya hai?")
        print("2. Windows par reader ka driver install hai?")
        print("3. Koi dusra NFC software reader ko pakde to nahi hai? Use band karo.")
        print("\nYaad rakho: bina USB reader ke Windows/Mac laptop NFC card nahi likh sakta.")
        return 1

    try:
        ok = read_card(clf) if args.read else write_card(clf, record)
    except KeyboardInterrupt:
        print("\nCancel kar diya.")
        ok = False
    finally:
        clf.close()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
