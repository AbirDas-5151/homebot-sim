from setuptools import find_packages, setup

package_name = 'homebot_basics'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Abir Das',
    maintainer_email='Addyabir111@gmail.com',
    description='First ROS 2 nodes for the home robot',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
                'console_scripts': [
            'heartbeat = homebot_basics.heartbeat:main',
            'closest_obstacle = homebot_basics.closest_obstacle:main',
            'drive = homebot_basics.drive:main', 
            'stop_before_wall = homebot_basics.stop_before_wall:main',
        ],
    },
)
