# -*- coding: utf-8 -*-

import uno

localContext = uno.getComponentContext()
resolver = localContext.ServiceManager.createInstanceWithContext(
                "com.sun.star.bridge.UnoUrlResolver", localContext )

ctx = resolver.resolve( "uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext" )
smgr = ctx.ServiceManager

oDesktop = smgr.createInstanceWithContext( 'com.sun.star.frame.Desktop',ctx)
from com.sun.star.beans import PropertyValue
PropVal = PropertyValue()
PropVal.Name = 'Hidden'
PropVal.Value = True
