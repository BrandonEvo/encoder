from django.shortcuts import render
from .libraries.codec import *

'''
@author  : Brandon Paredes
@desc    : Pantalla principal
'''
def main(_request):
    return render(_request, 'html/main.html')
