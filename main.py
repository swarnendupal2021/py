print("Document AI application started")
class Document:
    def __init__(self,content,filename):
        self.content = content
        self.filename = filename
        self.size=len(content)
    def display(self):
        return (f"content is: {self.content} and filename is: {self.filename} size is: {self.size}")


docobj = Document('kgkgkkg \n bnbnnb','newfile.txt')
print(docobj.display())