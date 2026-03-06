import network
class Test:
    ROBOT_LIBRARY_SCOPE = 'TEST SUITE'

    def create_session_test1(self):
        instance = network.create_connection_nw_device(_device_type="cisco_ios",
                                                       _host="192.168.0.254",
                                                       _username="admin",
                                                    _password="1234")

        instance.send_command_timing("enable")
        instance.send_command_timing("1234")

        return instance.send_command("show run ")

    def create_session_test2(self):
        instance = network.create_connection_nw_device(_device_type="cisco_ios",
                                                       _host="192.168.0.253",
                                                       _username="admin",
                                                    _password="1234")

        instance.send_command_timing("enable")
        instance.send_command_timing("1234")

        return instance.send_command("show run ")

