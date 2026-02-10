from setuptools import setup,find_packages
setup(name="nullsec-payload-honeypot",version="2.0.0",author="bad-antics",description="WiFi honeypot deployment and monitoring",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
