'OBS: Este arquivo está configurado para a simulaçao na máquina pessoal apresentada no vídeo.'

import paramiko

host = "192.168.56.106"
usuario = "webserver"
senha = "web123"  
arquivo_remoto = "/var/www/html/index.html"
arquivo_local = "C:/Users/user/Desktop/Trans_Arq/index.html"

ssh = paramiko.Transport((host, 22))
ssh.connect(username=usuario, password=senha)

sftp = paramiko.SFTPClient.from_transport(ssh)
sftp.get(arquivo_remoto, arquivo_local)

sftp.close()
ssh.close()

print("Arquivo copiado com sucesso!")