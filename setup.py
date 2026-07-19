'''
The setup.py file is meant to pack and distribute
python projects 
'''
from setuptools import find_packages,setup
from typing import List

def get_requirements() ->List[str]:
    """
    The function will return a list of requirements
    """
    requirement_list=[]
    try:
        with open('requirements.txt' ,'r') as file:
            lines=file.readlines()
            # process each line
            for line in lines:
                requirement=line.strip()
                # ignore empty lines and -e .
                if requirement and requirement !='-e .':
                    requirement_list.append(requirement)
    except FileNotFoundError:
        print('requirements.txt file not found')
    return requirement_list

setup(
    name='NetworkSecurity',
    author='Elmahdi',
    packages=find_packages(),
    install_requires=get_requirements()
)
