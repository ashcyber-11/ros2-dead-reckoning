from setuptools import find_packages, setup

package_name = 'auv_tasks'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(),
  data_files=[
    ('share/ament_index/resource_index/packages',
        ['resource/auv_tasks']),
    ('share/auv_tasks', ['package.xml']),
    ('share/auv_tasks/msg', ['msg/BotPose.msg']),
],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ashwina',
    maintainer_email='ashwina@example.com',
    description='AUV chat node package',
    license='Apache License 2.0',
    entry_points={
    'console_scripts': [
'commander_node = auv_tasks.commander_node:main',
'navigator_node = auv_tasks.navigator_node:main',    ],
},
)
