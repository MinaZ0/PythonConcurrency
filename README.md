# การทดลองเขียน Python Concurrency (BAISD Lab)

โปรเจกต์นี้เป็นการสาธิตการใช้งาน Concurrency และ Parallelism ในภาษา Python 3 รูปแบบ เพื่อเปรียบเทียบลักษณะการทำงานที่เหมาะสมกับงานแต่ละประเภท

## 1. Asyncio (Asynchronous I/O)
- **ลักษณะการทำงาน:** เป็น Single-threaded, Single-process ที่ใช้ Event Loop ในการสลับงานเมื่อมีการรอ (Awaiting)
- **ความเหมาะสม:** งานที่ต้องรอ I/O จำนวนมาก เช่น Web Scraping, API Calls หรือ Chat Server


## 2. Threading (Multi-threading)
- **ลักษณะการทำงาน:** แบ่งการทำงานออกเป็นหลาย Threads ภายใต้ Process เดียวกัน 
- **ข้อจำกัด:** ใน Python มี Global Interpreter Lock (GIL) ทำให้รันงานที่เป็นการคำนวณ (CPU-bound) พร้อมกันจริงๆ ไม่ได้
- **ความเหมาะสม:** งาน I/O-bound เช่น การอ่านเขียนไฟล์ หรือติดต่อ Database


## 3. Process Pool (Multi-processing)
- **ลักษณะการทำงาน:** สร้าง Process ใหม่แยกออกจากกัน ทำให้แต่ละ Process มี Interpreter และ Memory ของตัวเอง สามารถรันบน CPU หลาย Core ได้จริง (Parallelism)
- **ความเหมาะสม:** งานที่เน้นการคำนวณหนักๆ (CPU-bound) เช่น การประมวลผลภาพ (Computer Vision) หรือการคำนวณทางคณิตศาสตร์


---

## วิธีการรันโปรแกรม
1. ทดสอบ Asyncio: `python asyncio_test.py`
2. ทดสอบ Threading: `python thread_test.py`
3. ทดสอบ Process Pool: `python process_test.py`

## จัดทำโดย
- ชื่อ-นามสกุล: เอกนฤน ฟองสุวรรณ (กาย)
- รหัสนักศึกษา: 6810110433
- สาขา: AI Engineering, Prince of Songkhla University