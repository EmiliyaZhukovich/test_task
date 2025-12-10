import dns.resolver
import sys

def check_email_domain(email):
    try:
        domain = email.split('@')[1]
    except IndexError:
        return "Домен отсутствует"

    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        if mx_records:
            return "Домен валиден"
        else:
            return "MX-записи отсутствуют или некорректны"
    except dns.resolver.NXDOMAIN:
        return "Домен отсутствует"
    except dns.resolver.NoAnswer:
        return "MX-записи отсутствуют или некорректны"
    except Exception:
        return "MX-записи отсутствуют или некорректны"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python email_checker.py email1@example.com email2@example.com ...")
        sys.exit(1)

    emails = sys.argv[1:]
    for email in emails:
        status = check_email_domain(email)
        print(f"{email}: {status}")
