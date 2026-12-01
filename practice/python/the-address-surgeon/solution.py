def parse_address(address):
  parts = address.split(',')
  
  street = parts[0].strip()
  city = parts[1].strip()
  
  state_zip = parts[2].split(' ')
  
  state = state_zip[1].strip()
  zip_code = state_zip[2].strip()
  
  output = {"street": street, "city":city, "state":state, "zip":zip_code}
 
 
  
  return output


# Use address.split(',') to break on commas, strip() each piece, then split the last piece on its space to separate state and zip, and return a dict.
