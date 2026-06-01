from setuptools import setup
package_name = 'fern_rqt'
setup(
    name=package_name,
    version='2.0.0',
    packages=[package_name],
    package_dir={'': 'src'},
    data_files=[
    	('share/' + package_name + '/launch', [
    	    'launch/fern_rqt.launch.py'
    	]),
        ('share/' + package_name + '/config', [
            'config/fern_sim.perspective'
        ]),
        ('share/' + package_name + '/resource', [
            'resource/FernSimulatorSteeringGUI.ui',
            'resource/MissionControlGUI.ui'
        ]),
        ('share/' + package_name, ['plugin.xml']),
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Cameron Matthew',
    maintainer_email='cambobmat@icloud.com',
    description='RQT GUIs for fern_simulator',
    license='MIT',
    tests_require=['pytest'],
    scripts=['scripts/fern_simulator_steering_gui', 'scripts/mission_control_gui'],
)
