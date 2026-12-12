# Python Certificate Generator 🎓

A Python-based certificate generator that automatically creates personalised certificates from a registration list using a predefined certificate template.

## ✨ Features

- Generates individual certificates for registered participants.
- Skips blank rows and duplicate email addresses.
- Handles uppercase and lowercase email duplicates.
- Automatically adjusts font size for long names.
- Keeps participant names centred on the certificate.
- Saves certificates as individual PNG images.
- Combines all generated certificates into one PDF file.

## 🛠️ Technologies Used

- Python
- Pillow (PIL)
- CSV
- VS Code
- Git and GitHub


## 🚀 How to Run

1. Install Python.
2. Install Pillow:

   `pip install pillow`

3. Keep `certificate.py`, `certificate_template.png`, and `registrations.csv` in the same folder.
4. Run the script:

   `python certificate.py`

5. Generated certificates will be saved in the `certificates` folder.

## 📄 Output

The project generates:
- Individual PNG certificates for each valid participant.
- One combined PDF containing all certificates.

## 🤖 AI Assistance

ChatGPT was used for guidance, debugging, and improving the certificate generator.

One issue encountered during development was the positioning of participant names. The initial suggested position did not align correctly with the certificate design. I tested the output and adjusted the positioning to make the names properly centred.