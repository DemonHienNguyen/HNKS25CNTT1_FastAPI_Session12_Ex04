from fastapi import FastAPI, status, HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from database import data_base, engine, Base
from schema import RespondAPI, StudentOutput
from datetime import datetime, timezone
from typing import cast, Any
from student_service import delete_a_student
from model import StudentModel

Base.metadata.create_all(bind= engine)

app = FastAPI()

@app.exception_handler(HTTPException)
async def http_handler_error(request: Request, exc: HTTPException):
    if isinstance(exc.detail, dict):
        detail = cast(dict[str, Any], exc.detail)
        message = detail["message"]
        error = detail["error"]
    else:
        message = exc.detail
        error = None 
    return JSONResponse(
        status_code=exc.status_code,
        content=RespondAPI[None](
            status_code=exc.status_code,
            message= message,
            error=error,
            timestamp=datetime.now(timezone.utc).isoformat(),
            path= request.url.path
        ).model_dump(mode="json")
    )

@app.delete("/students/{student_id}", response_model= RespondAPI[StudentOutput], status_code=status.HTTP_202_ACCEPTED)
async def delete_student(request: Request, student_id: int, db: data_base):
    the_student_has_delete = delete_a_student(db, student_id)
    if not the_student_has_delete:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": f"Không tìm thấy mã sinh viên {student_id}",
                "error": "Not found student !"
            }
        )
    return RespondAPI(
        status_code=status.HTTP_202_ACCEPTED,
        message="Xóa sinh viên thành công",
        data=the_student_has_delete,
        error=None,
        timestamp=datetime.now(timezone.utc).isoformat(),
        path= request.url.path
    )
""" 
    INPUT: API SẼ NHẬN STUDENT_ID TỪ URL 
    OUTPUT: 
        + NẾU XÓA HỌC VIÊN THÀNH CÔNG:
        => THÔNG BÁO XÓA THÀNH CÔNG CHO CLIENT
        + NẾU KHÔNG TÌM THẤY SINH VIÊN:
        => THÔNG BÁO LỖI HTTP 404 VỚI KHÔNG TÌM THẤY 
        VỀ CLIENT 
        
    GIẢI PHÁP 1:
        TA SẼ QUERY DATA TRƯỚC RỒI LỌC SAU ĐÓ SẼ BẮT ĐẦU XÓA
        + NẾU CÓ SINH VIÊN THÌ SẼ XÓA SINH VIÊN KHỎI DATABASE 
        + NẾU KHÔNG CÓ SINH VIÊN TÌM  THẤY THÌ TRẢ VỀ NONE
        
    GIẢI PHÁP 2:
        + TA SẼ XÓA LUÔN VỚI QUERY VÀ DELETE 
        
    GIẢI PHÁP 1:
    ĐỘ DỄ HIỂU: CÓ 
    SỐ LƯỢNG CODE CẦN VIẾT: DÀI
    KHẢ NĂNG KIỂM SOÁT LỖI: RẤT TỐT 
    CÓ KIỂM TRA HỌC VIÊN TỒN TẠI: CÓ 
    MỨC ĐỘ PHÙ HỢP VỚI SQLALCHEMY: TỐT
    KHẢ NĂNG TÁCH LOGIC VÀO SERVICE:  CÓ
    
    GIẢI PHÁP 2:
    ĐỘ DỄ HIỂU: HƠI KHÓ HIỂU
    SỐ LƯỢNG CODE CẦN VIẾT: NGẮN 
    KHẢ NĂNG KIẾM SOÁT LỖI: TỐT
    CÓ KIỂM TRA HỌC VIÊN TỒN TẠI: CÓ 
    MỨC ĐỌ PHÙ HỢP VỚI SQLALCHEMY: KÉM
    KHẢ NĂNG TÁCH LOGIC VÀ SERVICE: CÓ
    
    
    CHỌN GIẢI PHÁP 1 VÌ GIẢI PHÁP 1 DỄ HIỂU VÀ PHÙ HỢP VỚI NGƯỜI LÀM 
"""