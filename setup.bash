   git clone 
   cd desktop-stream
   sudo apt-get update
   sudo apt-get install -y python3-pip ffmpeg
   pip3 install -r requirements.txt
   sudo cp desktop-stream.service /etc/systemd/system/
   sudo systemctl daemon-reload
   sudo systemctl enable desktop-stream
   sudo systemctl start desktop-stream