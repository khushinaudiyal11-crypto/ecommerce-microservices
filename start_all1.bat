@echo off
echo Starting all MAISON services...

start "User Service" cmd /k "cd /d C:\Users\NAUDIYAL\Desktop\ecommerce-microservices\user-service && uvicorn app.main:app --reload --port 8001"

timeout /t 2 /nobreak > nul

start "Product Service" cmd /k "cd /d C:\Users\NAUDIYAL\Desktop\ecommerce-microservices\product-service && uvicorn app.main:app --reload --port 8002"

timeout /t 2 /nobreak > nul

start "Order Service" cmd /k "cd /d C:\Users\NAUDIYAL\Desktop\ecommerce-microservices\order-service && uvicorn app.main:app --reload --port 8003"

timeout /t 2 /nobreak > nul

start "Payment Service" cmd /k "cd /d C:\Users\NAUDIYAL\Desktop\ecommerce-microservices\payment-service && uvicorn app.main:app --reload --port 8004"

timeout /t 2 /nobreak > nul

start "Tracking Service" cmd /k "cd /d C:\Users\NAUDIYAL\Desktop\ecommerce-microservices\tracking-service && uvicorn app.main:app --reload --port 8005"

timeout /t 2 /nobreak > nul

start "Notification Service" cmd /k "cd /d C:\Users\NAUDIYAL\Desktop\ecommerce-microservices\notification-service && uvicorn app.main:app --reload --port 8006"

timeout /t 2 /nobreak > nul

start "Frontend" cmd /k "cd /d C:\Users\NAUDIYAL\Desktop\ecommerce-microservices\frontend && python -m http.server 5500"

echo.
echo All MAISON services started!
echo.
echo User Service:         http://127.0.0.1:8001/docs
echo Product Service:      http://127.0.0.1:8002/docs
echo Order Service:        http://127.0.0.1:8003/docs
echo Payment Service:      http://127.0.0.1:8004/docs
echo Tracking Service:     http://127.0.0.1:8005/docs
echo Notification Service: http://127.0.0.1:8006/docs
echo Frontend:             http://127.0.0.1:5500
echo.
pause
