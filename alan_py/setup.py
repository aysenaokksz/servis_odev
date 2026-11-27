from setuptools import find_packages, setup

package_name = 'alan_py'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Sena',
    maintainer_email='aysenaoksuz@gmail.com',
    description='RectangleArea servisinin Python sunucusu ve istemcisi.',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'alan_server = alan_py.alan_server:main',
            'alan_client = alan_py.alan_client:main',
        ],
    },
)
