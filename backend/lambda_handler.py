from mangum import Mangum
from app.main import app
_handler=Mangum(app)
def handler(event,context):return _handler(event,context)