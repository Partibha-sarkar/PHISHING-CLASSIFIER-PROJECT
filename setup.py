from setuptools import find_packages , setup
from typing import List

def get_requirements(file_path : str) ->List[str]:
    '''
    This function will return the list of all tools from requirements.txt file
    '''
    HYPEN_DOT_E = "-e ."
    requirements =[]
    with open(file_path , 'r') as file_obj:
        file_obj = file_obj.readlines()
        requirements = [req.replace("\n" , "") for req in file_obj]

    if HYPEN_DOT_E in requirements:
        requirements.remove(HYPEN_DOT_E)

    
    return requirements


setup(
    name = "Website Phishing Classifier" ,
    version = "0.0.1" ,
    author = "Pratibha Sarkar" ,
    author_email= "pratibhasarkar922@gmail.com" ,
    packages= find_packages() ,
    install_requires= get_requirements('requirements.txt')
)