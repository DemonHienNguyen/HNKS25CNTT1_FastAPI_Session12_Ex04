from sqlalchemy.orm import Session
from model import StudentModel

def delete_a_student(db:Session, student_id:int):
    the_delete_student = db.query(StudentModel).filter(StudentModel.id == student_id).first()
    if the_delete_student:
        db.delete(the_delete_student)
        db.commit()

        return the_delete_student
    return None 
    