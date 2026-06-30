package com.working.demo.service;

import com.working.demo.entity.vo.activity.ActivityVO;

import java.util.List;

public interface ActivityService {

    List<ActivityVO> list(Integer limit, String keyword, String status);

    ActivityVO detail(String activityId, Integer userId);
}
