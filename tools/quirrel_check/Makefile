CXX ?= g++
CXXFLAGS ?= -std=c++17 -O2 -w
INCLUDES = \
	-Ivendor/include \
	-Ivendor/squirrel \
	-Ivendor/squirrel/compiler \
	-Ivendor/internal \
	-Ivendor/helpers

SRCS = \
	sq_check_main.cpp \
	$(wildcard vendor/squirrel/*.cpp) \
	$(wildcard vendor/squirrel/compiler/*.cpp) \
	$(wildcard vendor/squirrel/compiler/optimizations/*.cpp) \
	$(wildcard vendor/squirrel/compiler/static_analyzer/*.cpp)

TARGET = bin/sq_check

all: $(TARGET)

$(TARGET): $(SRCS)
	@mkdir -p bin
	$(CXX) $(CXXFLAGS) $(INCLUDES) $(SRCS) -o $(TARGET)

clean:
	rm -rf bin

.PHONY: all clean
