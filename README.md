## UniFi Controller API client in Python

[![License](https://img.shields.io/github/license/Therevoman/unifi-python-api-client)](https://github.com/Therevoman/unifi-python-api-client/blob/main/LICENSE)
[![Packagist Version](https://img.shields.io/packagist/v/therevoman/unifi-python-api-client)](https://packagist.org/packages/therevoman/unifi-python-api-client)
[![Downloads](https://img.shields.io/packagist/dt/therevoman/unifi-python-api-client)](https://packagist.org/packages/therevoman/unifi-python-api-client)
[![PHP Version](https://img.shields.io/packagist/php-v/therevoman/unifi-python-api-client)](https://packagist.org/packages/therevoman/unifi-python-api-client)


A python client that provides access to Ubiquiti's [**UniFi Network Application**](https://unifi-network.ui.com/) API.


## Supported Versions (so far just testing against my version, might support more)

| Software                             | Versions                                                  |
|--------------------------------------|-----------------------------------------------------------|
| UniFi Network Application/controller | 10.x (**10.0.154 is confirmed**) |
| UniFi OS                             | 5.x (**5.0.5 is confirmed**)                    |



## Requirements

- a server or desktop with:
  - Python 3 **3.12.x** or higher 
  - direct network connectivity between this server/desktop and the host and port where the UniFi Network Application is
    running (usually TCP port 8443, port 11443 for UniFi OS Server, or port 443 for UniFi OS consoles)
- you **must** use an admin **account with local access permissions** to access the API through this code.  see artofwifi blog linked from their github repo
- do **not** use UniFi Cloud accounts and do not enable MFA/2FA for the accounts that you use with this code


## UniFi OS Support

Many machines may work.  I am currently connecting to my UniFi Dream Machine SE and interacting with the UniFi PDU pro

UniFi OS-based consoles require you to connect using port **443** while **8443** which is used for
the self-hosted/software-based controllers. When connecting to **UniFi OS Server**, you are required to use port
**11443**.


## Installation

The preferred installation method is to clone this repository and modify client.py before running modify_pdu_outlets.py

```sh
git clone  therevoman/unifi-python-api-client
cd unifi-python-api-client
vim client.py
```

## Example usage

A quick and basic example of how to use the code:

```sh
python3 modify_pdu_outlets.py 0 on
#or
python3 modify_pdu_outlets.py 1 2 3 on
```


#### IMPORTANT NOTES:

1. This code will filter devices by MAC address and try to manipulate outlets regardless of the device type.  Please ensure you are using the correct MAC of the PDU you want to control.


## Functions/methods supported

This project currently only supports changing the state of a PDU port.



## Strong Attribution

This project was strongly influenced by the site `Art of WiFi` and is unifi controller api client implemented in PHP.  Please visit their site and repositories for more complete and better supported clients.  

- https://www.artofwifi.net
- https://github.com/Art-of-WiFi/UniFi-API-client


## Credits

This code is based on the work of Art of WiFi and the initial work by the following developers:

- https://www.artofwifi.net
- https://github.com/Art-of-WiFi/UniFi-API-client
- domwo: https://community.ui.com/questions/little-php-class-for-unifi-api/933d3fb3-b401-4499-993a-f9af079a4a3a
- fbagnol: https://github.com/fbagnol/class.unifi.php

and the API as published by Ubiquiti:

- https://dl.ui.com/unifi/8.6.9/unifi_sh_api

## Contributors

A big thanks to all the contributors who have helped with this project!

[![Contributors](https://img.shields.io/github/contributors/therevoman/unifi-python-api-client)](https://github.com/therevoman/unifi-python-api-client/graphs/contributors)

If you would like to contribute to this project, please open an issue and include
your suggestions or code there or else create a pull request.


## Important Disclaimer

Functions in this API client class may not be officially supported by Ubiquiti.  
Use at your own disgression as API's may not be supported in future versions of the UniFi Controller API.