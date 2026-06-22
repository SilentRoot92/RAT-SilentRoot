import os
import socket
from colors import Colors


class Banner:
   
    def get_local_ip():
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                s.connect(("8.8.8.8", 80))
                ip = s.getsockname()[0]
                s.close()
                return ip
            except:
                return "127.0.0.1"

   
    def mostrar_banner():
        style = f"""
            {Colors.BOLD}{Colors.GREEN}
            ╔══════════════════════════════════════════════════════════════╗
            ║                                                              ║
            ║    ██████╗  █████╗ ████████╗                                 ║
            ║    ██╔══██╗██╔══██╗╚══██╔══╝     Framework v1.0              ║
            ║    ██████╔╝███████║   ██║        Remote Administration       ║
            ║    ██╔══██╗██╔══██║   ██║        Toolkit - local             ║
            ║    ██║  ██║██║  ██║   ██║          :)                        ║
            ║    ╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝                                    ║
            ║                                                              ║
            ║     Git: SilentRoot                                          ║
            ║                                                              ║
            ╚══════════════════════════════════════════════════════════════╝
            {Colors.RESET}
            {Colors.CYAN}[+] Sistema Operativo: {os.uname().sysname}                        
            [+] Hostname: {socket.gethostname()}                               
            [+] IP LOCAL: {Banner.get_local_ip()}{Colors.RESET}

            {Colors.RED}[!] Para mostrar ayudar  'help' {Colors.RESET}
        """
        print(style)  
   

if __name__== "__main__":
    Banner.mostrar_banner()



# SE ME OCURRIO UNA MEJOR IDEA  PARA NO GENERAR TANTOS INPUT Y PROMPT PERSONALIDADOS XD
# class TerminalPrompt:
#     def __init__(self, simbolo=" > ",color=None):
#             self.simbolo = simbolo
#             self.color = color

#     def input(self, mensaje=""):
#           promp_str = f"{self.simbolo} {mensaje}"
#           if self.color:
#             colores = {
#                 'red'  : '\033[91m',
#                 'green': '\033[92m',
#                 'blue' : '\033[94m',
#                 'reset': '\033[0m'
#             }
#             promp_str = f"{colores.get(self.color, '')}{promp_str}{colores['reset']}"
#             return input(promp_str)
          



    





