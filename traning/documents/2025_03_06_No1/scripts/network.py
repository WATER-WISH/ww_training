from netmiko import ConnectHandler

def create_connection_nw_device(_host:str,
                                _username:str,
                                _password:str,
                                _device_type:str):

    connection = ConnectHandler(**{
        'device_type': _device_type,
        'host': _host,
        'username': _username,
        'password': _password,
        "port": 22,
    })

    return connection



if __name__ == "__main__":
    session = create_connection_nw_device(_device_type="cisco_ios",_host="192.168.0.254",_username="admin",
                                          _password="1234")

    print(session.send_command_timing('en',read_timeout=1))
    print(session.send_command_timing('1234', read_timeout=1))
    print(session.find_prompt())
    print(session.send_command('show run',read_timeout=60))

    pass