Step 1: Install Prerequisites
# Update system
sudo dnf update -y

# Install dependencies
sudo dnf -y install dnf-plugins-core

# Enable Docker CE repo
sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo

# Install Docker
sudo dnf install -y docker-ce docker-ce-cli containerd.io

# Enable and start Docker
sudo systemctl enable --now docker

# Verify
docker --version


Step 2: Create App Directory
mkdir -p ~/WeatherApp
cd ~/WeatherApp


Step 3: Clone the repo
git clone https://github.com/imrankhan57/WeatherApp.git

Step 4: Build Docker Image
From inside ~/WheatherApp:

docker build -t WeatherApp .


Step 5: Run Container

Use your real API key in the environment variable.
Run container mapping host:80 → container:80:

docker run -d --name weather1 -p 80:80 \
  -e OPENWEATHER_API_KEY=YOUR_API_KEY \
  weather-app
(Replace your API key here, you can also get free API key from https://home.openweathermap.org/api_keys)

Verify:
docker ps

Open in browser → http://<yourvmIP>/
(If accessing from LAN/WAN, ensure firewall allows port 80.)

sudo firewall-cmd --permanent --add-port=80/tcp
sudo firewall-cmd --reload

Sometime DOCKER firewall rules also drops packets so run the below cmd to Flush DOCKER iptables Chain
iptables -L
iptables -F DOCKER
iptables -L
systemctl restart docker
