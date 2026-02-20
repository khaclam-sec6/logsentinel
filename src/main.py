from detector import detect_bruteforce
from alert import write_report, show_alert

def main():
    result = detect_bruteforce()

    if result:
        show_alert(result)
        write_report(result)
    else:
        print("No attack detected.")

if __name__ == "__main__":
    main()