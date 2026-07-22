# TODO : Read_file, Get all file from a directory, write_file
"""
fun1() : 
read_file(path): 
read resumes -> extract data/ConnectionResetError
Return content in structured way with metadata
error handling

fun()2 : 
list_files 

"""

"""
Required library to do this project : 
pypdf
python-docx
pathlib ( to list files in dirs) -> modern way 
older way ( to use os library)

"""
from  pypdf  import PdfReader, PdfWriter
from docx import Document

from pathlib import Path
from datetime import datetime
from reportlab.pdfgen import canvas 

class FileSystem : 
    @classmethod
    def read_file(cls,filePath) : 
        if not Path(filePath).exists():
            raise FileNotFoundError
        file = Path(filePath)
        fileExtension = file.suffix
        print("entered in read file ",fileExtension.lower())
        text = ""

        if fileExtension.lower() == ".pdf":
            print("in pdf ")
            reader = PdfReader(filePath)
            for page in reader.pages: 
                text += page.extract_text()
        if fileExtension.lower() == ".docx":
            from docx import Document

            doc = Document(filePath)

            for para in doc.paragraphs:
                text += para.text

        if fileExtension.lower() == ".txt":
            with open(filePath) as f: 
                text = f.read()
                
        structured_data = { "content" : text,
                           "metatdata": cls.get_metadata(filePath)}
        return structured_data
    
    @classmethod
    def list_files(cls,directory : str, extension:str = None)-> list: 
        directory = Path(directory)
        files = []

        for file in directory.iterdir():
            if file.suffix == extension:
                file_metadata = cls.get_metadata(file)
                files.append(file_metadata)
        
        return files

    @classmethod
    def write_file(cls,filePath:str,content:str)->str:
        if not Path(filePath).exists() and Path(filePath).is_file(): 
            return "Incorrect File Path!"
        
        fileExtension = Path(filePath).suffix
        try : 
            if fileExtension.lower() == ".pdf":
                pdf_writer = canvas.Canvas(filePath)
                pdf_writer.drawString(100,750,content)
                pdf_writer.save() 

            if fileExtension.lower() == ".docx":
                doc = Document(filePath)
                doc.add_paragraph(content)
                doc.save(filePath)

            if fileExtension.lower() == ".txt":
                with open(filePath, "a") as f: 
                    f.write("\n"+content)

            return "File Written Successfully!"
        except :
            return "Some Error Occured, Unable to write file!"
            
    @classmethod
    def search_in_path(cls,filePath:str, keyword:str)-> dict: 
        try: 
            import re
            count = 0
            data = cls.read_file(filePath)
            content = data["content"]
            matches = re.finditer(keyword.lower(),content.lower(),re.IGNORECASE)
            contexts = []
            for match in matches: 
                start = max(0,match.start() - 20)
                end = min(len(content), match.end() + 20)

                contexts.append({
                    "match": match.group(),
                    "context": content[start:end],
                    # "position": match.start()
                })

                count +=1
            return {"success" : True,
                    "keyword": keyword,
                    "count":count,
                    "matches":contexts}
        except Exception as e: 
            return {
                "success" : False,
                "errror" : str(e)
            }
        
    @staticmethod
    def get_metadata(filePath : str)-> dict: 
        file = Path(filePath)
        metadata = {
            "name" : file.name,
            "extension":file.suffix,
            "size": file.stat().st_size,
            "modified": datetime.fromtimestamp(file.stat().st_mtime)
        }
        return metadata


class FileAssistantLLM:
    pass

# file_path = "PDFFastAPISlides.pdf"
# extension = ".pdf"
file_path = "Anjali_Kumari_resume.docx"
extension = ".docx"

# print(FileSystem.read_file(fileExtension=extension, filePath=file_path))

# print(FileSystem.list_files("LLM-Powered-file-system-assistant/core",".py"))
print(FileSystem.search_in_path(filePath=file_path,keyword="inventory"))
