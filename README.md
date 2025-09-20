# Weather Web App Deployment (Docker / CentOS 9 Stream)

A step-by-step guide to deploy the **Weather Web App** in a Docker container on CentOS 9 Stream.

---

## Prerequisites
- CentOS 9 Stream host (example: `mn1`)
- OpenWeatherMap API key ([Get one here](https://home.openweathermap.org/api_keys))

---

## 1. Install Docker

```bash
sudo dnf update -y
sudo dnf -y install dnf-plugins-core
sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
sudo dnf install -y docker-ce docker-ce-cli containerd.io
sudo systemctl enable --now docker
docker --version
2. Prepare App Directory
bash
Copy code
mkdir -p ~/WeatherApp
cd ~/WeatherApp
3. Clone the Repository
bash
Copy code
git clone https://github.com/imrankhan57/WeatherApp.git
cd WeatherApp
4. Build Docker Image
bash
Copy code
docker build -t weatherapp .
5. Run Container
Map host port 80 to container port 80 and pass your API key:

bash
Copy code
docker run -d --name weather1 -p 80:80 \
  -e OPENWEATHER_API_KEY=YOUR_API_KEY \
  weatherapp
Replace YOUR_API_KEY with your OpenWeatherMap API key.

6. Verify Container
bash
Copy code
docker ps
7. Access the Web App
Open your browser:

cpp
Copy code
http://<your-server-ip>/
Ensure firewall allows port 80 for LAN/WAN access.

8. Configure Firewall
bash
Copy code
sudo firewall-cmd --permanent --add-port=80/tcp
sudo firewall-cmd --reload
Optional: Flush Docker iptables if experiencing connectivity issues:

bash
Copy code
iptables -L
iptables -F DOCKER
sudo systemctl restart docker
