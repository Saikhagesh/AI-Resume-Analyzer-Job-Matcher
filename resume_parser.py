import PyPDF2
import docx

class ResumeParser:
    def __init__(self, file_path):
        self.file_path = file_path
        self.text = ''

    def extract_text(self):
        if self.file_path.endswith('.pdf'):
            with open(self.file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    self.text += page.extract_text() + '\n'
        elif self.file_path.endswith('.docx'):
            doc = docx.Document(self.file_path)
            for para in doc.paragraphs:
                self.text += para.text + '\n'
        return self.text

    def clean_text(self):
        # Placeholder for text cleaning logic
        cleaned_text = self.text.strip().replace('\n', ' ')
        return cleaned_text

    def extract_skills(self):
        skills = ['Python', 'Java', 'SQL', 'Communication', 'Teamwork']  # Sample skills
        extracted_skills = [skill for skill in skills if skill in self.clean_text()]
        return extracted_skills

    def tokenize(self, text):
        return text.split()
