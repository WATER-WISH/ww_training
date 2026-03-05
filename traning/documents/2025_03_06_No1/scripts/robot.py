import network
class test():
    ROBOT_LIBRARY_SCOPE = 'TEST SUITE'

    def create_session_test(self):
        network.create_connection_nw_device(_device_type="cisco_ios",_host="192.168.0.254",_username="admin",
                                            _password="1234")