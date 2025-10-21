from setuptools import find_packages, setup

package_name = 'temperature_monitor'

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
    maintainer='jannnn',
    maintainer_email='jannnn@todo.todo',
    description='TODO: A Simple temperature monitoring system',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'temperature_publisher = temperature_monitor.temperature_publisher:main',
            'temperature_subscriber = temperature_monitor.temperature_subscriber:main',
        ],
    },
)
