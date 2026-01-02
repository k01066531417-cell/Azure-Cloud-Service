# Azure-Cloud-Service

# 📷 Azure-based Image ReSize Service
MS Azure의 서버리스 아키텍처를 활용한 자동 이미지 리사이징 및 관리 시스템입니다.

### 🌟 Project Overview
사용자가 고해상도 이미지를 업로드하면, Azure Functions가 이를 감지하여 미리 설정된 규격으로 자동 리사이징하고, 처리된 메타데이터를 데이터베이스에 기록하는 효율적인 클라우드 네이티브 서비스입니다.

### 🛠 Tech Stacks & Azure Services (Actual Usage)
프로젝트 구현을 위해 다음과 같은 Azure 인프라를 직접 구성하고 활용했습니다:
- [cite_start]**Compute (Azure Functions):** 이미지 처리를 위한 서버리스 이벤트 트리거 로직 구현 
- [cite_start]**Storage (Blob Storage):** 원본 및 리사이징된 이미지 저장을 위한 비정형 데이터 스토리지 운영 
- [cite_start]**Databases (SQL Database):** 이미지 이름, 크기, 처리 시간 등 메타데이터 관리 
- [cite_start]**Networking:** 서비스 간의 안전한 통신 및 데이터 전송 최적화 

### 🚀 Key Features
1. **Event-Driven Architecture:** Blob Storage에 파일이 생성되는 순간 즉시 리사이징 프로세스 시작
2. **Auto-Scaling:** 컴퓨팅 자원을 미리 할당하지 않고, 요청량에 따라 Azure Functions가 자동 확장
3. **DB Logging:** 모든 처리 이력을 SQL DB에 저장하여 추후 모니터링 및 관리 가능

![Project Architecture](architecture.png)

### 💡 What I Learned
- 클라우드 환경에서 **Storage와 Compute를 연동**하는 아키텍처 설계 능력을 길렀습니다.
- [cite_start]실제 청구 내역(Billing)을 확인하며 **비용 효율적인 클라우드 자원 관리**의 중요성을 체득했습니다.
