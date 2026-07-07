import json
from pathlib import Path
from notas_app.models.note import Note


def save_notes(notes:list[Note]):
    dict_notes = [note.to_dict() for note in notes]

    file_path = verifica(pasta, arquivo)

    with open(file_path, "w", encoding="utf-8") as nt:
        json.dump(dict_notes, nt, indent=4, ensure_ascii=False)


def load_notes() -> list[Note]:
    file_path = verifica(pasta, arquivo)

    with open(file_path, "r", encoding="utf-8") as nt:
        notes_date = json.load(nt)
    
    return [Note.from_dict(note) for note in notes_date]


def delete_note(note_id:str, notes:list[Note]):
    nova_lista = [note for note in notes if note.get_id() != note_id]
    save_notes(nova_lista)
    return nova_lista


def verifica(pasta, arquivo):
    path_pasta = Path(pasta)
    path_data = path_pasta / arquivo

    path_pasta.mkdir(exist_ok = True)

    if not path_data.exists():
        path_data.write_text("[]")
    
    return path_data


pasta = r"src\notas_app\data"
arquivo = "notas.json"

