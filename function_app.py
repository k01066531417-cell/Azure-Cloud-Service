import azure.functions as func
import logging
from PIL import Image
import io

# Azure Function - Blob Trigger를 이용한 이미지 리사이징
def main(myblob: func.InputStream, outputblob: func.Out[bytes]):
    logging.info(f"Python blob trigger function processed blob \n"
                 f"Name: {myblob.name}\n"
                 f"Blob Size: {myblob.length} bytes")

    try:
        # 1. 이미지 로드
        img = Image.open(myblob)
        
        # 2. 리사이징 (예: 50% 축소)
        width, height = img.size
        img = img.resize((width // 2, height // 2))

        # 3. 결과 저장 및 출력 Blob으로 전송
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format=img.format)
        outputblob.set(img_byte_arr.getvalue())

        logging.info("Image resizing and storage to Blob completed successfully.")

    except Exception as e:
        logging.error(f"Error processing image: {e}")
