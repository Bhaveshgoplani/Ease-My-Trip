from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

# res = tavily_search("Best hotels in Mumbai")
# print(res)

res = search_flights("Plan 3 days Japan trip from Mumbai")
print(res)
