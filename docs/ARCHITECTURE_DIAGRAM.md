# Architecture Diagram (Mermaid)

---
**Project Context:**
- This project was completed as a learning exercise in 2022 for the 12th standard curriculum.
- The architecture and code are designed for educational purposes, demonstrating modularity, security, and professional standards.


```mermaid
flowchart TD
    A[User Login] --> B{Authentication}
    B -- Valid --> C[Main Menu]
    B -- Invalid --> Z[Exit]
    C --> D[Register Patient]
    C --> E[Register Doctor]
    C --> F[Register Worker]
    C --> G[Show Patient Details]
    C --> H[Show Doctor Details]
    C --> I[Show Worker Details]
    C --> J[Auxiliary Emergency Code]
    C --> K[Exit]
    D --> L[(MySQL DB)]
    E --> L
    F --> L
    G --> L
    H --> L
    I --> L
    J --> M[Emergency Instructions]
```

> This diagram illustrates the modular flow of the Hospital Management System, showing user authentication, main menu options, and database interactions.
