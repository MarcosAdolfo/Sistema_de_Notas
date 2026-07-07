from datetime import date
import uuid


class Note:
    def __init__(self,title:str, content:str, tags:list[str]):
        self._id = str(uuid.uuid4())
        self._title = title
        self._content = content
        self._tags = tags
        self._date = date.today()
    

    def get_title(self):
        return self._title
    

    def get_content(self):
        return self._content
    

    def get_tags(self):
        return self._tags
    

    def get_id(self):
        return self._id
    
    
    def get_date(self):
        return self._date.strftime("%d/%m/%Y")
    

    def _set_date(self,date_str:str):
        self._date = date.fromisoformat(date_str)
    

    def _set_id(self,id:str):
        self._id = id
    

    def to_dict(self):
        return {'id':self._id,
                'title':self._title,
                'content':self._content,
                'tags':self._tags,
                'date':self._date.isoformat()}
    

    @staticmethod
    def from_dict(data):
        note = Note(data["title"],data["content"],data["tags"])
        note._set_id(data["id"])
        note._set_date(data["date"])

        return note
